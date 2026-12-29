# Operations: running and watching

**Learning goal:** After this chapter you learn about an outage before the users do, and find the cause in the records.

**Prerequisites:** chapters @delivery and @debugging. Start with your state from chapter @delivery, with the practice server running and Aimee on it.

> **Tested with:** Every program, command and output was run on Ubuntu 26.04 LTS with Podman 5.7.0, podman-compose 1.5.0, OpenSSH, Go and Python from Ubuntu, on 29 December 2026. The rented server was a container on the same computer, and the telephone was a small program. The question in the section on traces was answered by Qwen3.5 with 4 billion parameters on this computer. The measured times belong to this machine. Not tried out: a real server, a real telephone, a message service such as ntfy, Prometheus as a collector, macOS and Windows.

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

Each rule has a paragraph in `docs/alarms.md`, written on a calm afternoon: what it means, where to look, what to do. If you cannot write the paragraph, delete the rule. The chapter ["Monitoring and detecting"](https://github.com/rbe/security-book/blob/main/chapters/monitoring/content/monitoring.md) of the Security Book adds two more tests for a rule: how often does it ring for nothing, and when did it last ring rightly, if only in a trial? (The English edition of that book is still being written. For now, the links lead to the German text.)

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

`aimeed copy` sends such a copy to its output, and SSH carries it to your computer. The direction matters. The server has no key for the place where the copies lie. Somebody who breaks into the server can spoil the next copy, and cannot touch the old ones. The chapter ["Backups that nobody can delete"](https://github.com/rbe/security-book/blob/main/chapters/server-backup/content/server-backup.md) of the Security Book is built on this idea, and goes on to a second place that accepts additions only. You want that too, in case your own computer burns or gets stolen. The middle of `operations/fetch.sh`:

```sh {file=operations/fetch.sh}
	# The proof: this copy can be used, and what was deleted can be taken out of it.
	cp backups/new.db backups/trial.db
	AIMEE_DB=backups/trial.db bin/aimeed forget < backups/deleted
	rm backups/trial.db
	mv backups/new.db "backups/aimee-$today.db"
```

Every night, the new copy is opened as if it were needed. If that fails, the script ends, no file gets the name of today, and after 26 hours the watcher rings. (What `forget` does comes in the next section.) Write a note called "Bramble" with the text "The neighbor of the vet told me in confidence", then fetch:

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

This is the core of a **deletion policy**: it names, for each kind of data, how long it stays, what starts the clock, and what deletes it. The chapter ["Data protection in the office"](https://github.com/rbe/security-book/blob/main/chapters/data-protection/content/data-protection.md) of the Security Book shows one for a company, with the periods that the law demands. Aimee's stands in `docs/deleting.md`. Some of its lines:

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

Four causes, and no name among them. "The assistant forgot a line" would be true and useless, because the next one will forget another line. John Allspaw described in 2012 how they did this at the web shop Etsy: whoever was involved in an outage gives a detailed account, without fear of punishment [9]. The article refers to the safety researcher Sidney Dekker [9]. The reason is practical. The person who made the slip knows best why it looked right at that moment. If they have to be afraid, you will not hear it. The chapter ["Responding and improving"](https://github.com/rbe/security-book/blob/main/chapters/responding/content/responding.md) of the Security Book has five questions for such a review after an attack, and it too looks for causes and not for culprits.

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

At the shelter, the telephone rang in December, on a Tuesday at ten: 9 percent of the disk was free. Somebody had put photos of the donkey on the server. Wiebke moved them before lunch, and no volunteer ever heard of it. She brought cake anyway.

### Review questions

1. Aimee's `/health` said "well" while nobody could save a note. Which rule finds this outage, and what does it look at?
2. Why does the watcher not run on the same server as Aimee?
3. The log shows `GET /note/{name}` in place of the name. What would be lost, and what is gained?
4. The nightly copy has arrived every day for a year. What do you know about your backup?
5. Why are deleted notes not removed from the old copies as well?
6. "The cause was human error." What is wrong with this sentence in a review?

<details>
<summary>Answers</summary>

1. "A request failed", or "Requests fail" if there are several. They count the answers with a status from 500, whatever the reason is.
2. A server that is down, or cut off from the network, cannot report it.
3. You cannot see which note a request was about. In return, the log tells nothing about the notes and may be kept, copied and read by more people.
4. That a file arrived. Whether you can work with it again shows only when you restore it.
5. The copies protect against deleting by mistake and by attackers. If deletions reached them, they would not. So they expire, and the deletions are repeated at a restore.
6. It ends the search too early. People will always make slips. The question is why this one could get as far as the users.

</details>

### New terms

observability, metric, trace, alert, availability, recovery, postmortem, deletion policy. Short explanations are in the glossary (chapter @glossary).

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

Wiebke, the shelter, its donkey, Bramble's note and the assistant's change are invented, and so are the four weeks of questions. The logs, times and messages are real, from our practice server.
