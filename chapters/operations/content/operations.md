# Operations: running and watching

**Learning goal:** After this chapter you learn about an outage before the users do, and find the cause in the records.

**Prerequisites:** chapters @delivery and @debugging. Start with your state from chapter @delivery, with the practice server running and Aimee on it.

> **Tested with:** Every program, command and output was run on Ubuntu 26.04 LTS with Podman 5.7.0, podman-compose 1.5.0, OpenSSH, Go and Python from Ubuntu, on 29 December 2026. The rented server was a container on the same computer, and the telephone was a small program. The question in [the section on traces](#logs-metrics-and-traces) was answered by Qwen3.5 with 4 billion parameters on this computer. The measured times belong to this machine. The famous failures are told from the reports named under "Sources", and only the calculations in them were repeated. Not tried out: a real server, a real telephone, a message service such as ntfy, Prometheus as a collector, macOS and Windows.

## Nobody told me: how you learn about an outage

Wiebke looks after Aimee for an animal shelter. The volunteers write down which dog bites, which cat needs which pills, and who has asked about the old donkey. On a Friday in November, she brings cake. "By the way," says one of the volunteers between two bites, "saving has been broken since Monday. We thought you knew."

On the refrigerator hang eleven notes on paper. Wiebke opens Aimee on her telephone. The search works. The page that says whether Aimee is well says that Aimee is well.

She had looked in on Sunday, and everything was fine. She had been told nothing for four days, because each volunteer assumed that somebody else had called. And there was worse to come: the nightly copies had stopped two weeks before, in a window that nobody reads.

Users are bad reporters, and it is not their job. Some simply leave. If you work alone, you also sleep, travel and eat cake, so the service itself has to come to you. If an AI writes along, there is one more reason: some of its mistakes pass every test and show only after days of real use, like the one that caught Wiebke. We will meet it at the end of this chapter.

How much outage is acceptable? **Availability** is the share of the time in which a service does its job. The shares sound alike, and the hours behind them do not:

| Availability | May be down in 30 days | What that asks of you |
|---|---|---|
| 99 % | 7 hours 12 minutes | you repair it after work |
| 99.9 % | 43 minutes | somebody always has a telephone at hand |
| 99.99 % | 4 minutes | no human is fast enough, a second server has to take over |

For an animal shelter, the first line will do. Decide it before the outage, together with those who use the service, because it says how loud your alarms have to be.

### Bring your Aimee up to date

This chapter adds a watcher, copies and a plan for deleting. The leading language is Go, a little Python does the evaluation, and shell scripts connect the computers. Fetch the folder `operations` of the [examples](https://github.com/rbe/software-development-examples). It changes the database, and chapter @delivery says how such a change travels: alone, and first. (If you delivered a column of your own in its exercise, begin with a new practice server: only one step can be number 7.) So copy only `store/sqlite/schema.go` over yours, and deliver it:

```console {os="Linux, macOS"}
$ git add store/sqlite/schema.go
$ git commit -m "Give every note a random number"
$ sh delivery/image.sh
$ id=$(git rev-parse --short=12 HEAD)
$ podman save localhost/aimee:$id | ssh server sh aimee/receive.sh load
Loaded image: localhost/aimee:4978a525e640
$ ssh server sh aimee/receive.sh release $id
version 4978a525e640 is well
```

If your pipeline still runs, a push does the last four steps. Now copy the rest of the folder, run `make`, commit, and deliver in the same way. Then bring the new settings to the server with `sh delivery/server.sh apply`.

The watcher and the copies get a key each, with the method of chapter @cloud. Repeat these three lines with `night` in place of `numbers`:

```console {os="Linux, macOS"}
$ ssh-keygen -t ed25519 -N "" -C numbers -f ~/.ssh/aimee-numbers
$ echo "restrict,command=\"sh aimee/care.sh numbers\" $(cat ~/.ssh/aimee-numbers.pub)" | ssh server "cat >> .ssh/authorized_keys"
$ tail -n 13 rehearsal/ssh-config >> ~/.ssh/config
```

(The third line is needed only once. It adds the entries `server-numbers` and `server-night`.) Both keys lead to one script, `care.sh`, and neither of them can do anything else:

```console {os="Linux, macOS"}
$ ssh server-night cat aimee/.env
I know only copy, deleted, log and tidy.
```

## Logs, metrics and traces

What can the running Aimee tell you? You need three kinds of records, because they answer three kinds of questions.

**What happened?** The log knows. You know logs from chapter @debugging. A service that runs for months needs lines that a program can search, so `aimeed` now writes them with Go's package `slog`, as pairs of name and value. Log in, search, and write a note. Then look:

```console {os="Linux, macOS"}
$ ssh server podman logs aimee_aimee_1
time=... level=INFO msg=request route="POST /login" status=303 ms=38 trace=6a3ae1ff
...
time=... level=INFO msg=request route=/search status=200 ms=0 trace=2bdf9dd9
time=... level=INFO msg=request route=/notes status=201 ms=1 trace=c475c183
```

There is something missing on purpose. Who was it, what was searched, and what is the note called? A log is read by more people than the database, it is copied around, and it is often forgotten. So the line has the pattern of the address, such as `GET /note/{name}`, and not the address itself. A test sends a request for a note with a telling name and fails if that name appears in the log.

**How much, how often, how long?** For that you would have to count lines. A **metric** is a number that the program keeps counting by itself. It costs a few bytes, no matter whether ten people visit or ten thousand:

```console {os="Linux, macOS"}
$ ssh server-numbers | grep -v "#"
aimee_requests_total{route="/notes",status="201"} 1
aimee_requests_total{route="/search",status="200"} 1
aimee_requests_total{route="POST /login",status="303"} 1
aimee_request_seconds_bucket{le="0.1"} 3
aimee_request_seconds_bucket{le="0.5"} 3
...
aimee_disk_free_ratio 0.243401
```

A counter only grows. What interests you is the difference between two looks. The lines with `bucket` say how many answers took at most so long: here, all three were done within a tenth of a second. This says more than an average, in which one answer of a minute hides behind a hundred fast ones.

One function around all pages does both, the log line and the counting:

```go {file=cmd/aimeed/numbers.go}
		took := time.Since(start)
		numbers.Add(measure.Requests, fmt.Sprintf(`route=%q,status="%d"`, r.Pattern, answer.status), 1)
		numbers.Took(measure.Seconds, took)
		if r.Pattern != "GET /health" { // every few seconds, and never interesting
			slog.InfoContext(r.Context(), "request", "route", r.Pattern, "status", answer.status, "ms", took.Milliseconds())
		}
```

It is the decorator from chapter @design-patterns: what stands inside does not know that it is being counted. The text form of the numbers belongs to Prometheus, a widespread open-source toolkit that collects such numbers from many programs, stores them and compares them with rules [1]. Aimee writes it with a hundred lines of its own. If you have five services one day, a real Prometheus can read them all, in the form that they have already.

The numbers are nobody else's business. They show when people work and which pages exist. `aimeed` answers for them only on `127.0.0.1` inside its container, and they reach you through SSH. From outside, `https://aimee.test/numbers` gives a 404.

**Where did the time go?** One question to Aimee passes through several programs: `aimeed`, the service for meaning, the language model twice. If the answer takes 18 seconds, whose fault is it? Look at the end of each line above. `trace` is a random number that each request gets at the beginning. It goes along to every service that Aimee asks, and all of them write it down. A **trace** is what you get when you collect these lines, the way of one request through all programs. For this one, everything ran on our own computer, with a local model and two files as logs:

```console {os="Linux, macOS"}
$ grep -h 102ecb5f aimeed.log embed.log
11:52:05 msg=model step=query ms=6682 read=223 written=5 ok=true
11:52:05 msg=embed path=/question status=200 ms=35
11:52:05 msg=search way=both hits=7 ms=40
11:52:16 msg=model step=answer ms=11577 read=398 written=18 ok=true
11:52:16 msg=request route=/ask status=200 ms=18302
```

(Shortened, and put in order by hand.) The search took 40 milliseconds, and 35 of those went to the vector. The two calls of the model took everything else. Whoever makes the search faster now has not looked.

The number travels in the header `traceparent`, as a standard of the W3C describes it, so that programs from different makers understand each other [2]. Inside Aimee, it needs a way through all functions. In Go, that way is the `ctx`:

```go {file=trace/trace.go}
// Pass writes the number into a request to another service, in the form of the standard W3C Trace Context.
func Pass(ctx context.Context, header http.Header) {
	if number, ok := ctx.Value(key{}).(string); ok {
		header.Set("traceparent", "00-"+number+"-"+number[:16]+"-01")
	}
}
```

For this, `core` had to take a `ctx` in many places where it had none. That repaired something else on the way. Until now, `aimeed` could not be stopped while it made vectors for a long note. Now the end of `ctx` reaches the calculation too.

Together, the three make a system **observable**: you can find out from outside what happens inside, also for questions that you had not thought of when you built it. The noun is **observability**. The project OpenTelemetry, which collects tools and formats for all three, describes it in much the same way [3].

> **Remember:** The metric says that something is wrong. The trace says where. The log says what.

## Alerts worth waking up for

Records are no use while nobody reads them. An **alert** is a message that a program sends because a rule has been broken. Before writing any rule, follow the message on its way:

![Five stations from left to right: the fault, the look every 30 seconds, the rule, the message, the human. Below each station stands how it can fail. An arrow at the bottom leads from the look to the human: every morning, the message that the alarm works.](../images/alarm-path.svg)
*Figure: Every station can fail, and then it is silent. So the alarm reports each morning that it works.*

The first station decides about the place. A server without power cannot tell you that it has no power. So `aimee-alarm`, our watcher, runs on another computer, in another building if possible. It takes over from the small function `look.py` in chapter @cloud, which could only ask whether the page was there. It visits Aimee as everybody does, by name, through the certificate and Caddy, every 30 seconds. Rob Ewaschuk, who wrote the chapter on monitoring in Google's book about operations, separates two views: from outside, as a user sees it, and from inside, with the numbers that the system shows about itself [4]. We take both.

### Eight rules

What deserves a message? Ewaschuk's demand is strict: every message that calls a human must be one on which the human can act [4]. This is the beginning of Aimee's list:

```go {file=cmd/aimee-alarm/rules.go}
var rules = []rule{
	{"Aimee does not answer", true, 3, func(_, now look) string { return now.problem }},
	{"Requests fail", true, 1, func(before, now look) string { return failed(before, now, 3) }},
	{"A request failed", false, 1, func(before, now look) string { return failed(before, now, 1) }},
```

`true` means: at any hour of the night. `3` in the first rule means: three bad looks in a row, because one lost packet is no outage. The other two count the answers with a status from 500 in the last ten looks. Three of them wake you, a single one waits for the day. The single one is there for small services: at the shelter, somebody tried to save about three times a day, and a rule for large websites would have slept through it. Neither rule asks why. A full disk, a broken program and a wrong setting all look the same to the volunteer.

The other five concern what will hurt soon, and they wait for the day: no numbers from the server, less than 10 percent of the disk free, a certificate with less than 14 days left, no copy for 26 hours, and the limit for questions reached. The disk is the interesting one. It is a cause and not an effect, and nobody suffers yet. A warning is still right, because it leaves you days to act in peace.

Each rule has a paragraph in `docs/alarms.md`, written on a calm afternoon: what it means, where to look, what to do. If you cannot write the paragraph, delete the rule. The chapter ["Monitoring and Detecting"](https://github.com/rbe/security-book/blob/main/chapters/monitoring/content/monitoring.md) of the Security Book adds two more tests for a rule: how often does it ring for nothing, and when did it last ring rightly, if only in a trial?

Too many messages are as bad as none. An AI that is asked for monitoring easily delivers thirty rules, one for each number it can find. After a week, you swipe them away unread, and among them the one that matters.

### Let it ring

Start the telephone in one terminal. It is a program of twenty lines that shows what arrives:

```console {os="Linux, macOS"}
$ python3 operations/phone.py
```

And the watcher in another:

```console {os=Linux}
$ export AIMEE_ADDRESS=https://aimee.test AIMEE_THROUGH=127.0.0.1:8443 SSL_CERT_FILE=rehearsal/root.crt
$ export AIMEE_NUMBERS="ssh server-numbers" AIMEE_ALARM_TO=http://127.0.0.1:8070
$ bin/aimee-alarm
```

`AIMEE_THROUGH` and `SSL_CERT_FILE` are there only for the rehearsal, whose name and certificates nobody else knows. (On macOS, Go asks the system which authorities it trusts and ignores `SSL_CERT_FILE`. Run the watcher in a Linux container there.) Now stop Aimee in a third terminal, look at the clock, and guess how long it will take:

```console {os="Linux, macOS"}
$ ssh server podman stop aimee_aimee_1
```

We stopped it at 12:23:59, and started it again a minute and a half later. The telephone showed:

```text
12:23:09    No fresh copy: there is none
12:23:09    The alarm works: 1 of 1 looks were good, 1 faults are open
12:25:19 !! Aimee does not answer: no answer in 10s
12:25:39 !! Over: Aimee does not answer: 30s after the message
```

80 seconds: up to 30 until the next look, two more looks, and 10 seconds of patience, because Caddy holds on to a visitor while Aimee is away. If you want it faster, you pay with false alarms.

Each fault is reported once, and once that it is over. If a message does not get through, the next look tries again.

What if the watcher's own computer is switched off? Then nothing comes, and nothing looks exactly like "all is well". Hence the message in the morning. You will notice when it is missing.

For a real telephone, you need a service that turns a request into a message. `ntfy`, for example, takes the text by `POST` and understands the headers `Title` and `Priority` that our watcher sends [5]. It is open source, and you can also run it yourself, but then on a third computer. Whoever knows the name of your topic there can read along, so choose one that nobody guesses [5]. And keep the messages free of notes and people.

## Backup, and the restore that proves it

On 31 January 2017, somebody at GitLab deleted the directory of the wrong database server late in the evening. It was a slip, while repairing something else. Then they looked for the copies. The nightly job had been failing, because it used the wrong version of a program. The mails about that had been rejected by the receiving side. The service was gone for some 18 hours, and what had been written in about six hours was lost, among it at least 5,000 projects. GitLab published all of it. One sentence of their report explains the rest: "Because there was no ownership, as a result nobody was responsible for testing this procedure" [6].

**Recovery** is the way from a loss back to a service that works. The copy is only the material for it. So this section makes a copy, and does not believe in it until it has been used.

### Fetch it

Can you simply copy `aimee.db`? While Aimee is writing, you would get half of the old state and half of the new one. SQLite has a command that writes a consistent copy of a database in use, and leaves out the remains of deleted rows [7]:

```go {file=store/sqlite/copy.go}
func (s *Store) CopyTo(path string) error {
	_, err := s.db.Exec("VACUUM INTO ?", path)
	return err
}
```

`aimeed copy` sends such a copy to its output, and SSH carries it to your computer. The direction matters. The server has no key for the place where the copies lie. Somebody who breaks into the server can spoil the next copy, and cannot touch the old ones. The chapter ["Backups That Nobody Can Delete"](https://github.com/rbe/security-book/blob/main/chapters/server-backup/content/server-backup.md) of the Security Book is built on this idea, and goes on to a second place that accepts additions only. You want that too, in case your own computer burns or gets stolen. The middle of `operations/fetch.sh`:

```sh {file=operations/fetch.sh}
	# The proof: this copy can be used, and what was deleted can be taken out of it.
	cp backups/new.db backups/trial.db
	AIMEE_DB=backups/trial.db bin/aimeed forget < backups/deleted
	rm backups/trial.db
	mv backups/new.db "backups/aimee-$today.db"
```

Every night, the new copy is opened as if it were needed. If that fails, the script ends, no file gets the name of today, and after 26 hours the watcher rings. (What `forget` does comes in [the next section](#personal-data-in-backups-and-logs-a-plan-for-deleting).) Write a note called "Bramble" with the text "The neighbor of the vet told me in confidence", then fetch:

```console {os="Linux, macOS"}
$ sh operations/fetch.sh night
The copy is whole: 42 notes, and 0 deleted again
$ ls backups logs
backups:
aimee-2026-12-29.db  deleted

logs:
2026-12-29.log
```

The log came along, so that the last lines of a dead server are not lost with it. In real life, `cron` or a timer of the system starts this script once a night.

### Bring it back

```console {os="Linux, macOS"}
$ sh operations/restore.sh backups/aimee-2026-12-29.db
The copy is whole: 41 notes, and 1 deleted again
version 4e4cb72960e3 is well
```

(You will still see 42 and 0 here. We had already deleted Bramble, as you will in a moment.) It took less than two seconds, with 42 notes. In the exercise, the server will be gone too.

For this script, you use your own key. The key of the night refuses, because whoever restores can also replace everything with something old. The database from before moves to a folder `failed`, in case the restore was the mistake.

Two numbers belong into your plan, and you should have measured both: how much may be lost, and how long may it take? With one copy in 24 hours, up to a day of notes is lost. If that is too much, copy more often.

> **Careful:** A copy on the same disk, or in the same account at the same provider, is lost together with the original. And a copy that nobody has ever restored is a hope.

## Personal data in backups and logs: a plan for deleting

Now the copies turn against you. Somebody regrets the note about Bramble and deletes it. You can use the button, or `curl` as in chapter @cloud. The restore has ended your login, so log in anew first:

```console {os="Linux, macOS"}
$ curl -K rehearsal/visitor -c cookies.txt -d name=fenna --data-urlencode 'password=...' https://aimee.test/login
$ curl -K rehearsal/visitor -b cookies.txt -X POST https://aimee.test/note/2026-12-29-bramble.txt/delete
$ grep -c confidence backups/aimee-2026-12-29.db
3
```

Aimee finds nothing more, chapter @semantic-search saw to that, down to the bytes in the file. The copy of last night still has the sentence. After a restore, it would be back, and nobody would notice except the neighbor of the vet.

Should we delete it from the copies too? Then a deletion by mistake, or by an attacker, would reach the copies, and they would protect against nothing. So there are two rules in place of one. Nobody ever changes a copy, and no copy gets older than 30 days. And whoever restores one takes out first what has been deleted since.

For the second rule, somebody must remember what was deleted, without remembering what it was. A list of titles would be a fine archive of all the things that people wanted to be rid of. So every note got a random number, and only this number stays:

```go {file=store/sqlite/schema.go}
	CREATE TABLE deleted (key TEXT PRIMARY KEY);
	CREATE TRIGGER number_new AFTER INSERT ON documents BEGIN
		UPDATE documents SET key = lower(hex(randomblob(16))) WHERE id = new.id;
	END;
	CREATE TRIGGER remember_deleted AFTER DELETE ON documents BEGIN
		INSERT INTO deleted (key) VALUES (old.key);
	END;`,
```

A *trigger* is a rule that the database itself follows whenever a table changes. We use one here, because a note can go in several ways: by the button, from the folder, and in the exercise with its owner. The next way will be written by somebody, or by some AI, that does not know about the list. The trigger does not mind.

Why not take a hash of the title, which cannot be turned back? Because it can be guessed: hash ten thousand likely titles, and compare.

The list must not lie only on the server, or it is lost together with it. So your computer fetches it every few minutes:

```console {os="Linux, macOS"}
$ sh operations/fetch.sh deleted
$ cat backups/deleted
6c143d957e0b2999644caf81bbebd95d
```

Run the restore from above once more. Now it says `41 notes, and 1 deleted again`. Log in anew, search for "confidence", and you get no hit. `forget` did that, before the copy ever reached the server. It also ended all logins, because somebody may have logged out after the copy was made. What remains is a gap of a few minutes: a note deleted just before the server burns down comes back.

This is the core of a **deletion policy**: it names, for each kind of data, how long it stays, what starts the clock, and what deletes it. The chapter ["Data Protection in the Office"](https://github.com/rbe/security-book/blob/main/chapters/data-protection/content/data-protection.md) of the Security Book shows one for a company, with the periods that the law demands. Aimee's stands in `docs/deleting.md`. Some of its lines:

| What | Until | What deletes it |
|---|---|---|
| a note, its words and vectors | its owner deletes it | `aimeed`, at once |
| the last deleted note, for undo | logout, at most an hour | `web/undo.go` |
| all notes, in a nightly copy | 30 days | `operations/fetch.sh` |
| all notes, in `before.tar` | the new version is well, otherwise 7 days | `delivery/receive.sh`, `operations/care.sh` |
| the database in `failed/` | 7 days | `operations/care.sh` |
| the log | 14 days | `operations/fetch.sh` |
| random numbers of deleted notes | no end: they lead nowhere | |

The third column is the one that is missing in most such plans. A period on paper deletes nothing. Three of these lines had no answer when we wrote the table: `before.tar` lay on the server forever, the log had no end, and the undo kept a deleted note in memory until `aimeed` was restarted. The table found them.

Once in three months, look at `ls backups logs`. The oldest file is at the top of each list. If one is older than allowed, the plan was a wish. The data protection authorities of the EU ask for the second half as well: in their report of 2025, they say that organizations should keep track of what they were asked to erase, and repeat it on restored systems [8]. None of this is legal advice.

> **Tip:** Copies from before the random numbers know nothing of them, and `forget` cannot help there. Delete these, once the first new one has been tried out.

## Watch the cost and the answers

Aimee can be up, fast and wrong. No rule so far notices if a provider puts a new model behind the old name, or if every answer turns into "I don't know". A language model also sends a bill, and a loop in some program can ask all night.

Against the loop, there is the limit per day from chapter @answers-with-sources, and now a message when it is reached. The slow changes need a longer look. The table `questions` counts for each day how many questions were asked, how many were answered, how often the answer was "I don't know", and how many tokens were read and written. It holds no question. `operations/report.py` adds it up by week and compares:

```python {file=operations/report.py}
        if last.answered + last.unknown >= 20 and last.lost > 2 * usual.lost:
            texts.append(f'"I don\'t know" in {last.lost:.0%} of the answers, before it was {usual.lost:.0%}')
        each, was = last.read / max(1, last.asked), usual.read / max(1, usual.asked)
        if last.asked >= 20 and each > 1.5 * was:
            texts.append(f"{each:.0f} tokens read for each question, before it was {was:.0f}")
```

The condition `>= 20` keeps it quiet when three questions happen to go wrong. The script reads the newest copy, so it disturbs nobody. `parts/weeks.py` makes four invented weeks, and in the last one something has changed:

```console {os="Linux, macOS"}
$ python3 parts/weeks.py
$ AIMEE_PRICE_READ=0.15 AIMEE_PRICE_WRITTEN=0.15 python3 operations/report.py weeks.db
week of     asked  don't know  read each    cost
2026-11-02     57         14%        590    0.01
2026-11-09     57         14%        590    0.01
2026-11-16     57         14%        590    0.01
2026-11-23     57         47%       1010    0.01
Look at this: "I don't know" in 47% of the answers, before it was 14%
Look at this: 1010 tokens read for each question, before it was 590
```

The prices are dollars for a million tokens, as we found them in chapter @answers-with-sources for a small model. A cent a week is nothing. Because of the money alone, nobody would have looked. The number of tokens per question moved all the same, and it moved for the same reason as the answers. So watch the ratios. They hardly depend on how many people came.

More "I don't know" can also mean that people have begun to ask for things that are in no note. That would be good to know, and it would be no fault. To tell the two apart, you need questions whose answers you know. Chapter @answers-with-sources gave you some. Ask them once a week, on your own computer, with a fresh login in `AIMEE_SESSION` (chapter @semantic-search):

```console {os="Linux, macOS"}
$ python3 clients/judge.py --at-least 15 evaluation/known.tsv
```

`--at-least` is new. With it, the program ends with an error if fewer questions went well. Take a limit a little below what your model reaches today. Because the notes and the questions stay the same, only the model or your own code can have moved. And if a provider offers a model name with a version or date in it, use that one, so that a new model comes on a day that you choose.

What did we not count? Who asks, and what. It would help to improve Aimee, and it would be a record of people's worries. Decide such things before the table exists. Once the data is there, somebody finds a use for it.

## Postmortem: learn from an outage

Back to the shelter. What had happened there? On 1 November, an assistant had improved the nightly copy, for a good reason:

```diff
-	file, err := os.CreateTemp("", "aimee-*.db")
+	file, err := os.CreateTemp(filepath.Dir(database), "copy-*.db") // /tmp may be too small
 	if err != nil {
 		return err
 	}
-	defer os.Remove(file.Name())
 	defer file.Close()
```

The line that is missing is easy to overlook. The copy arrives, it is whole, all tests are green. And every night, a complete database stays behind on the server's disk. `parts/full.sh` plays the month in a few seconds, on a disk of 3 megabytes that exists only for this script. Before you start it, write down what you expect: which requests fail, and what does `/health` say?

```console {os=Linux}
$ git apply parts/night.patch
$ make bin/aimeed
$ podman unshare unshare --mount sh parts/full.sh
night 93: a new note gets the status 500
health: {"well":true,"version":"unknown"}
search: 200
tmpfs           3.0M  3.0M   48K  99% /home/you/aimee/small
...
aimee_requests_total{route="POST /new",status="500"} 1
time=... level=ERROR msg=failed error="database or disk is full (13)" trace=afad0589
```

There it is in the records, with the reason and in one line. Nobody had read it, because nobody had been called. Reading works, writing does not, and `/health` only reads. Take the patch back with `git checkout cmd` and `make bin/aimeed`.

A **postmortem** is a written review after an outage: what happened, why it was possible, and what changes now. Wiebke's lies in `docs/reviews`. It starts with the effect on the people, then come the times, and then this part:

```text {file=docs/reviews/2026-11-30-full-disk.md}
- No test asked what the copy leaves behind.
- The disk was not watched, and the end of the nightly job was not either.
- `/health` only reads. It said "well" all the time.
- The volunteers did not know whom to tell.
```

Four causes, and no name among them. "The assistant forgot a line" would be true and useless, because the next one will forget another line. John Allspaw described in 2012 how they did this at the web shop Etsy: whoever was involved in an outage gives a detailed account, without fear of punishment [9]. The article refers to the safety researcher Sidney Dekker [9]. The reason is practical. The person who made the slip knows best why it looked right at that moment. If they have to be afraid, you will not hear it. The chapter ["Responding and Improving"](https://github.com/rbe/security-book/blob/main/chapters/responding/content/responding.md) of the Security Book has five questions for such a review after an attack, and it too looks for causes and not for culprits.

You can hold a review alone. Write it within a few days, because you will forget quickly how the thing looked before you knew the answer. An AI can sort the times from the log for you. It was not there, though, so what people thought and what they did must come from them.

A review ends in changes, each with a name and a date. For the shelter, these are a test, three alarms, and a line on the error page that says whom to tell. The last one is still open. The test fails if anything stays behind:

```go {file=cmd/aimeed/copy_test.go}
	for folder, want := range map[string]int{folder: 1, temporary: 0} {
		if files, _ := os.ReadDir(folder); len(files) != want {
			t.Errorf("%d files in %s, want %d", len(files), folder, want)
		}
	}
```

One proposal was turned down, and the review says why. Should `/health` try to write something, so that it notices a full disk? Chapter @delivery uses the answer to decide whether a new version stays. With a full disk, every new version would be "not well", also the one that repairs the fault, and the old one would be no better. So `/health` says whether the program works, and the rule for failed requests says whether people get what they want.

## Famous failures, and what they have in common

At the shelter, some notes were lost. Other failures killed people or cost hundreds of millions. We can learn from them, because somebody investigated and the reports are public. Here are six, each with the question that you can ask of your own program.

Be careful with the sums of money that are told with such stories. They often differ by a factor of two, because one counts the rocket and another the whole mission. So we give a sum only where we know who calculated it.

### Therac-25: the locks that were taken out

The Therac-25 was a machine that treated cancer with radiation. Between June 1985 and January 1987, it gave six patients far too much of it, and three of them died of the overdose [10]. Two different faults were found in the software. Both are old acquaintances.

The first was a race condition (chapter @concurrency). If the operator corrected an entry on the screen within eight seconds, while the magnets were still being set, one part of the program did not notice the correction. Slow operators never saw the fault, and practiced ones did.

The second was an overflow. A variable said whether a certain part still had to be checked: 0 meant no, everything else yes. To say yes, the program did not set it to 1, it added 1 each time. The variable had one byte:

```go {file=parts/failures/passes.go}
	var toCheck uint8 // 0 means: nothing to check
	for pass := 1; pass <= 600; pass++ {
		toCheck++ // meant as: set it to something other than 0
		if toCheck == 0 {
			fmt.Println("pass", pass, "- the check is skipped")
		}
	}
```

At which passes does it print something?

```console {os=all}
$ go run parts/failures/passes.go
pass 256 - the check is skipped
pass 512 - the check is skipped
```

Whoever pressed the button in just that moment got the beam without the check.

But these two lines are not the real cause. The older model, the Therac-20, had the first fault too. There, it hurt nobody, because separate circuits in the hardware did not let the beam start. The only sign was a blown fuse now and then. The new model relied on software for much of this. Hospitals reported burns, and the maker answered that the machine could not have caused them. Nancy Leveson and Clark Turner, who investigated the accidents, warn against repairing one fault after the other: there will always be another one. **Ask: what stops the damage if this program is wrong?**

### Ariane 5: code that had always worked

On 4 June 1996, the first Ariane 5 broke up about 40 seconds after its start, with four research satellites on board [11]. The part of the software that failed came from Ariane 4 and had done its work there for years.

It turned a floating-point number of 64 bits into an integer of 16 bits. The number grew with the horizontal speed, and Ariane 5 flies a different path and gets faster sideways. The value no longer fitted. In Rust, you can see three possible ends of this story:

```rust {file=parts/failures/bias.rs}
fn to_i16(value: f64) -> Option<i16> {
    if value >= -32768.0 && value <= 32767.0 { Some(value as i16) } else { None }
}
```

```console {os="Linux, macOS"}
$ rustc --edition 2024 parts/failures/bias.rs
$ ./bias
20000: as gives 20000, checked Some(20000)
40000: as gives 32767, checked None
```

`as` quietly delivers the largest number there is. `to_i16` says that there is no answer, and the caller has to decide. The third end is that of Ariane: the program reported an error, and the rule for errors was to switch the computer off. The backup computer had done the same a moment before, for the same reason, because it ran the same program. The main computer then took the error report for flight data and turned the engines as far as they would go.

Three details are worth remembering. The team had looked at seven such conversions and protected four. For the other three, they had assumed that the values stay small, which was true for Ariane 4. The calculation was of no use at all after the start of an Ariane 5; it ran on because it always had. And nobody had tested the part with the flight path of the new rocket. **Ask: which assumptions come along with code that I reuse, and where are they written down?** That is a precondition from chapter @design. The question also fits code from an AI, which has seen the solution somewhere else and does not tell you what was true there.

### Patriot: a tenth of a second, cut off

On 25 February 1991, a Patriot battery in Saudi Arabia did not fire at an approaching missile, which hit a barracks. 28 soldiers died [12]. The battery had been running for more than 100 hours.

Its clock counted tenths of a second, exactly, as an integer. To calculate with them, the program multiplied by 0.1, and you know from chapter @numbers-and-text that a tenth has no end in the binary system. It is often said that a rounding error of floating-point numbers was to blame. It was simpler: the value was *cut off* to fit into 24 bits. That can be repeated:

```python {file=parts/failures/tenth.py}
PLACES = 2**23
stored = int(0.1 * PLACES) / PLACES  # int cuts off and does not round

for hours in (1, 8, 20, 100):
    tenths = hours * 60 * 60 * 10
    print(f"after {hours:3} hours: {tenths * (0.1 - stored):.4f} seconds behind")
```

```console {os=all}
$ python3 parts/failures/tenth.py
after   1 hours: 0.0034 seconds behind
after   8 hours: 0.0275 seconds behind
after  20 hours: 0.0687 seconds behind
after 100 hours: 0.3433 seconds behind
```

These are the numbers in the report. A third of a second is little, unless you are looking for something that flies more than a kilometer in each second. After about 20 hours, the radar looked in the wrong place.

The fault was known. The users had been warned that "very long" running times were a problem, but nobody had said how long that is. A restart would have helped and takes about a minute. The repaired software arrived on the day after. **Ask: what changes in my program if it runs for a month?** The shelter's disk is the harmless version.

### Mars Climate Orbiter: a number without a unit

In September 1999, NASA's Mars Climate Orbiter came much too close to Mars and was lost. The plan had been a height of 226 kilometers, and a later calculation gave 57 [13]. One program on the ground wrote its numbers in pound-seconds, and the next one read them as newton-seconds, as agreed. The factor between them is 4.45.

The number was right in one program and wrong in the other, and nothing in the file said so. A type of its own for each unit would have refused the mix-up inside *one* program (chapter @types). Between two programs, only a name such as `impulse_newton_seconds` helps, or a test that sends real data all the way through. That test was missing. And there had been signs: navigators had noticed for months that something did not fit, and reported it only informally. **Ask: what do my numbers mean, and does it say so where they leave the program?**

### Knight Capital: seven servers out of eight

On 1 August 2012, the trading company Knight Capital lost more than 460 million dollars in 45 minutes [14]. New code was to go to eight servers, and it reached seven. Nobody checked.

The new code used a flag again that had belonged to an old function. The old function had not been used since 2003, and it was still there. On the eighth server, the flag now woke it up. It was supposed to stop as soon as an order was filled, but the part that counted had been moved in 2005, without a test. So it bought and sold without an end: 212 orders became more than four million trades.

Before the stock exchange opened, a system had sent 97 e-mails with an error message. They were not meant as an alarm, and nobody acted on them. Then came the attempt to go back: the new code was removed from the seven good servers, while the flag was still set, and now all eight did the wrong thing.

You have met every part of this: servers that differ, a flag that nobody cleaned up, dead code, an alarm without a reader, a rollback that had never been tried. **Ask: do all my servers run the same version, and who tells me if not?**

### CrowdStrike: everywhere at once

On 19 July 2024, at 4:09 UTC, the security company CrowdStrike sent a new file with rules to computers all over the world. At 5:27, it withdrew the file. By then, millions of Windows computers had crashed [15], 8.5 million by Microsoft's count [16]. Many had to be repaired by hand, one by one. An insurance analyst estimated the damage for the 500 largest American companies at 5.4 billion dollars, without Microsoft [16].

The rules used 21 values, and the program supplied 20. It reached for the 21st, beyond the end of the array, as in chapter @memory. The tests had not noticed, because there the 21st value was always "anything goes" and was never looked at. The program that checked such files expected 21 values as well, and let it pass.

Every one of these mistakes could happen to you. The size of the damage has another reason: the file went to everybody at the same time. The remedy has a name. In a **canary release**, a few computers get the new version first. If they stay well, more follow, and then the rest. The name comes from the birds that miners took along, because gas harmed the birds before the people. For Aimee, a flag that is on for fenna only does the same in small (chapter @delivery). It also applies to what does not look like a program: a file with rules or settings can break as much as code. **Ask: how many people does my next change reach in the first minute?**

### Expensive without a crash

Three more cases show other ways of losing money.

- **Rare.** In 1994, Intel's Pentium processor divided wrongly for certain numbers, because a few entries were missing in a table. Intel had found the fault itself, and called it extremely minor when a professor of mathematics made it known. The anger grew, Intel exchanged the processors, and put the cost at 475 million dollars [17]. How often a fault occurs is one question. Whether people still trust you is another.
- **Known for decades.** Programs that stored years with two digits would have taken 2000 for 1900. The repair before the turn of the year cost about 100 billion dollars in the United States alone, by an estimate of their government from 1999 [18]. Little happened that night. How much of that was thanks to the work, nobody can measure: prevention that succeeds is invisible. The next date is in chapter @numbers-and-text, in 2038.
- **Too large.** From 2002, the English health service wanted one electronic record for every patient, in a program of 11.4 billion pounds. In 2011, the auditors found that this aim would not be reached, and that the 2.7 billion spent on these records until then were not worth the money [19]. No line of code was to blame. Chapter @scoping is about cutting such a wish into pieces that prove themselves one at a time.

### Apollo 11: the computer that let go of the right things

One case went the other way. On 20 July 1969, minutes before the first landing on the Moon, the computer of the lunar module reported an alarm several times: too much to do. A radar that the landing itself did not need was taking about 13 percent of its time [20].

The program was prepared for having too much work. Every job had a priority, a design by Hal Laning. On an alarm, the software restarted itself, dropped what was less important, and went on with the steering from the last saved point [20]. Margaret Hamilton led the group at MIT that wrote the software for the flights. In a letter of 1971, Hamilton doubted that the landing would have succeeded without this recovery [21].

The priorities had not been made for this radar. They worked because somebody had asked beforehand what may be left undone when not everything can be done. **Ask: if my program has too much to do, what does it drop first, and did I choose that?** For Aimee, answering a search matters more than building a new index.

### The same causes, again and again

None of the six programs that failed was attacked. Nobody did anything strange either. Lay the reports side by side, and the same causes return:

| Cause | Where | What helps | Chapter |
|---|---|---|---|
| an assumption that was true elsewhere | Ariane, Therac-25 | write it down as a precondition, and test with the new data | @design |
| a number without a unit or a limit | Orbiter, Ariane, Patriot | types, checked conversions, integers for time | @types, @numbers-and-text |
| servers that are not alike | Knight Capital | one image, and a comparison after each delivery | @delivery |
| dead code and old flags | Knight Capital, Ariane | delete them | @clean-code |
| a test that does not look | CrowdStrike | a counter-check: can this test fail? | @first-tests |
| a change for everybody at once | CrowdStrike | canary release, and a tried way back | @delivery |
| warnings that nobody acts on | Therac-25, Patriot, Orbiter, Knight Capital | alarms with a reader and an action | here |

What helps against the faults that nobody has thought of? An **invariant**, which you know from chapter @design: a statement that must always hold, whatever happens. "The dose is never above this limit." "We never hold shares for more than this sum." Check it in a second place that shares no code with the first, and let it stop the program. Knight had limits, but not at the point where the orders went out. Tests can look for a broken invariant too, with thousands of random inputs, as in chapter @haskell.

And if you build something that can hurt people, a chapter is not enough. There are rules and experts for such software, and they exist because of cases like these.

## Exercise: break it, and bring it back

### Part A: how long until it rings? (30 minutes)

Let the watcher run, and prepare three faults on the practice server. Write down for each one, before you try it, whether it will ring, with which message, and after how many seconds. Then measure.

1. Stop Caddy instead of Aimee: `ssh server podman stop aimee_front_1`.
2. Stop the watcher itself.
3. Set `AIMEE_NUMBERS="ssh server-nobody"` for the watcher.

Change `AIMEE_INTERVAL` to `5s` and repeat the first one. Is the time shorter in the same proportion?

### Part B: the server is gone (40 minutes)

Write a note that you want to keep and one that you delete after the copy. Run `fetch.sh night`, delete, run `fetch.sh deleted`. Then throw the server away, look at the clock, and build a new one:

```console {os="Linux, macOS"}
$ podman compose -f rehearsal/compose.yaml down -v
$ sh rehearsal/begin.sh
$ ssh-keygen -R "[127.0.0.1]:2222"
$ ssh root@server sh < prepare.sh
$ podman tag localhost/aimee:$(git rev-parse --short=12 HEAD) localhost/aimee
$ podman save -m localhost/aimee docker.io/library/caddy:2.11.9 | ssh server podman load
$ ssh server mkdir -p aimee
$ scp -r front collection server:aimee/
$ sh delivery/server.sh apply
```

The rest is yours: bring back the notes. Which note is there, and which one is not? What else is missing on the new server that no copy contains?

### Part C: somebody leaves (60 minutes)

Fenna stops helping, and wants all her data deleted. Write `aimeed leave NAME`. It deletes the account and all its notes. Then answer with a trial: if you restore the copy of last night afterwards, what of Fenna comes back? Repair that too, and add a line to `docs/deleting.md`. An assistant may write the code. You write the test first.

<details>
<summary>Hints for the solution</summary>

**Part A.** The first look after the fault comes after 0 to 30 seconds, and it takes three. When Caddy is gone, the connection breaks off at once, without the 10 seconds of patience. If the watcher is stopped, there is no message, today. The third fault needs five looks, and it waits until the day.

**Part B.** `sh operations/restore.sh` with the newest file in `backups`. Compare the lines in `.ssh/authorized_keys` with your list of keys from chapter @delivery. With us, everything took 8 seconds, because no server had to be ordered and nothing downloaded.

**Part C.** `DELETE FROM users WHERE name = ?` is enough for the notes: they go with their owner, and the trigger sees each of them. Try it on a copy of the database: on the server, Fenna also owns the folder of notes. The account itself has no random number, and so the copy brings it back, with the name and the hash of the password. The shortest way is a random number for each user as well, in a new step of the schema, and a trigger that uses the same list. `Forget` then has to look into both tables.

</details>

### How to check your solution

- **A:** With the interval of 30 seconds, the message about Caddy comes after 60 to 90 seconds, and `Over:` follows after you start Caddy again. With `5s`, it takes 10 to 15. In `looks.tsv`, you find three bad lines before the message. Counter-check: a stop of 20 seconds gives a bad line at most, and no message.
- **B:** `restore.sh` says `1 deleted again`. The note that you kept is found, and the deleted one is not. Counter-check: move `backups/deleted` aside, put an empty file in its place and restore again, and the deleted note is back. Then return the list to its place and restore once more. Your keys `numbers` and `night` are missing on the new server, and the watcher tells you so.
- **C:** After `forget`, `sqlite3 backups/ready.db "SELECT name FROM users"` no longer shows fenna. (`restore.sh` deletes this file at the end, so make your own copy for the trial.) Counter-check: without the second trigger, the name is there.

At the end, stop the watcher and the telephone with Ctrl+C. The practice server can go: `podman compose -f rehearsal/compose.yaml down -v`.

## Summary

- Decide with the users how much outage is acceptable. 99 percent means seven hours of outage in a month.
- Metrics say that something is wrong, traces where, logs what. None of them needs names of people or notes.
- The watcher runs on another computer and visits the service as users do. Every rule needs something that you can do about it.
- The alarm reports each morning that it works, because a broken one is as silent as a good day.
- Fetch the copies, and use each one once. Only a restore proves that there is a backup.
- Copies are never changed and never get old. A list of random numbers keeps deleted notes from coming back with them.
- Watch "I don't know" and the tokens per question, and ask questions with known answers once a week.
- A review looks for what made the outage possible, and it ends in changes with names and dates.
- Famous failures have ordinary causes: assumptions that came along with old code, numbers without a unit, servers that differ, and changes that reach everybody at once. Ask what stops the damage if the program is wrong.

At the shelter, the telephone rang in December, on a Tuesday at ten: 9 percent of the disk was free. Somebody had put photos of the donkey on the server. Wiebke moved them before lunch, and no volunteer ever heard of it. She brought cake anyway.

### Review questions

1. Aimee's `/health` said "well" while nobody could save a note. Which rule finds this outage, and what does it look at?
2. Why does the watcher not run on the same server as Aimee?
3. The log shows `GET /note/{name}` in place of the name. What would be lost, and what is gained?
4. The nightly copy has arrived every day for a year. What do you know about your backup?
5. Why are deleted notes not removed from the old copies as well?
6. "The cause was human error." What is wrong with this sentence in a review?
7. Ariane 5 had a second computer in case the first one failed. Why did it not help?

<details>
<summary>Answers</summary>

1. "A request failed", or "Requests fail" if there are several. They count the answers with a status from 500, whatever the reason is.
2. A server that is down, or cut off from the network, cannot report it.
3. You cannot see which note a request was about. In return, the log tells nothing about the notes and may be kept, copied and read by more people.
4. That a file arrived. Whether you can work with it again shows only when you restore it.
5. The copies protect against deleting by mistake and by attackers. If deletions reached them, they would not. So they expire, and the deletions are repeated at a restore.
6. It ends the search too early. People will always make slips. The question is why this one could get as far as the users.
7. It ran the same program with the same input, so it had the same fault. A second computer helps against broken hardware. Against a mistake in the program, you need a second way that is different.

</details>

### New terms

observability, metric, trace, alert, availability, recovery, postmortem, deletion policy, canary release. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee is complete: it finds, it answers, it runs on a server, and it calls you when it needs you. You built it over many chapters, each step with a plan that somebody else had made. In chapter @one-weekend, the plan is yours. You begin on a Friday evening with nothing but an idea, and you have two days.

## Sources {-}

1. Prometheus documentation, "Overview", <https://prometheus.io/docs/introduction/overview/>, and "Exposition formats", <https://prometheus.io/docs/instrumenting/exposition_formats/>
2. W3C, "Trace Context", Recommendation of 23 November 2021, <https://www.w3.org/TR/trace-context/>
3. OpenTelemetry documentation, "Observability primer", <https://opentelemetry.io/docs/concepts/observability-primer>
4. Rob Ewaschuk: "Monitoring Distributed Systems", chapter 6 of "Site Reliability Engineering", Google, <https://sre.google/sre-book/monitoring-distributed-systems/>
5. ntfy documentation, "Publishing", <https://docs.ntfy.sh/publish>
6. GitLab, "Postmortem of database outage of January 31", 10 February 2017, <https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/>
7. SQLite, "VACUUM", <https://www.sqlite.org/lang_vacuum.html>
8. European Data Protection Board, report on the right to erasure, coordinated enforcement of 2025, <https://www.edpb.europa.eu/system/files/2026-02/edpb_cef-report_2025_right-to-erasure_en.pdf>
9. John Allspaw: "Blameless PostMortems and a Just Culture", 22 May 2012, <https://www.etsy.com/codeascraft/blameless-postmortems>
10. Nancy G. Leveson, Clark S. Turner: "An Investigation of the Therac-25 Accidents", IEEE Computer, July 1993, <https://web.mit.edu/6.033/2004/wwwdocs/papers/Therac_1.html> and the following parts
11. J. L. Lions and others: "Ariane 5: Flight 501 Failure", report by the inquiry board, 19 July 1996, <https://www-users.cse.umn.edu/~arnold/disasters/ariane5rep.html>
12. United States General Accounting Office: "Patriot Missile Defense: Software Problem Led to System Failure at Dhahran, Saudi Arabia", February 1992, <https://www.gao.gov/assets/imtec-92-26.pdf>
13. NASA: "Mars Climate Orbiter Mishap Investigation Board, Phase I Report", 10 November 1999, <https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf>
14. United States Securities and Exchange Commission: order against Knight Capital Americas LLC, 16 October 2013, <https://contracts.justia.com/companies/kcg-holdings-inc-18985/contract/555902>; press release, <https://www.sec.gov/news/press-release/2013-222>
15. CrowdStrike: "Channel File 291 Incident: Root Cause Analysis", 6 August 2024, <https://crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf>; for the times, "Preliminary Post Incident Review", <https://www.crowdstrike.com/en-us/blog/falcon-content-update-preliminary-post-incident-report/>
16. Microsoft: "Helping our customers through the CrowdStrike outage", 20 July 2024, <https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/>; for the estimate by Parametrix, ITPro, <https://www.itpro.com/software/millions-of-devices-bricked-and-dollar54-billion-in-losses-the-cost-of-the-crowdstrike-outage-continues-to-mount>
17. Intel, annual report for 1994, <https://www.intel.com/content/www/us/en/history/history-1994-annual-report.html>; for the cause, Ken Shirriff: "Intel's $475 million error: the silicon behind the Pentium division bug", December 2024, <https://www.righto.com/2024/12/this-die-photo-of-pentium-shows.html>
18. United States Department of Commerce: "The Economics of Y2K and the Impact on the United States", 17 November 1999, <https://2017-2021.commerce.gov/sites/default/files/migrated/reports/y2k_1.pdf>
19. National Audit Office: "The National Programme for IT in the NHS: an update on the delivery of detailed care records systems", 18 May 2011, <https://www.nao.org.uk/wp-content/uploads/2011/05/1012888.pdf>
20. Don Eyles: "Tales from the Lunar Module Guidance Computer", 2004, <https://klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004_z.htm>
21. Computer History Museum: "2017 CHM Fellow Margaret Hamilton", <https://computerhistory.org/blog/2017-chm-fellow-margaret-hamilton/>; the letter is "Computer Got Loaded", Datamation, 1 March 1971, quoted in Wikipedia, "Margaret Hamilton (software engineer)", <https://en.wikipedia.org/wiki/Margaret_Hamilton_(software_engineer)>

Wiebke, the shelter, its donkey, Bramble's note and the assistant's change are invented, and so are the four weeks of questions. The logs, times and messages are real, from our practice server.
